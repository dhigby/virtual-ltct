<?php
// PHPUnit tests for issue #147: lesson pages are "Mark as done" (manual completion), carry
// their estimated time as a description shown on the course page, and sit in one section.
//
// Synthetic data only, in the PHPUnit database: every name here is a fixture value, never a
// real learner, course or organisation. Where this runs is spec 004's plan.md "Testing".

namespace local_ltuse;

use core_external\external_api;
use local_ltuse\external\create_page;
use local_ltuse\external\merge_sections;

/**
 * The manual rule, the deliberate reset, page descriptions and merging the old sections.
 *
 * @package    local_ltuse
 * @category   test
 * @covers     \local_ltuse\external\create_page
 * @covers     \local_ltuse\external\merge_sections
 * @covers     \local_ltuse\util
 */
final class lesson_pages_test extends \advanced_testcase {

    /** A description as the publisher sends it: the lesson's Estimated time line, rendered. */
    private const TIME = '<p><strong>Estimated time:</strong> 30 minutes</p>';

    /** @var \stdClass ltct:fixture-a, completion on, four sections */
    private $course;

    protected function setUp(): void {
        global $CFG;
        parent::setUp();
        $this->resetAfterTest();
        $this->setAdminUser();
        $CFG->enablecompletion = 1;
        $this->course = $this->getDataGenerator()->create_course(['idnumber' => 'ltct:fixture-a',
            'fullname' => 'Fixture course', 'numsections' => 4, 'enablecompletion' => 1]);
    }

    /**
     * Publish one page as the publisher does, and clean the reply as the web service layer would.
     *
     * @param string $key the module's number
     * @param int $section
     * @param string $completion
     * @param array $extra more create_page parameters
     * @return array
     */
    private function page(string $key, int $section, string $completion, array $extra = []): array {
        $args = array_merge([
            'courseidnumber' => 'ltct:fixture-a',
            'idnumber' => 'ltct:fixture-a:' . $key,
            'name' => 'Lesson ' . $key,
            'content' => '<p>Fixture lesson ' . $key . '</p>',
            'section' => $section,
            'contentitemid' => 0,
            'visible' => 1,
            'intro' => '',
            'syncfiles' => false,
            'keepfiles' => [],
            'completion' => $completion,
            'resetcompletion' => false,
        ], $extra);
        return external_api::clean_returnvalue(create_page::execute_returns(),
            create_page::execute(...array_values($args)));
    }

    /**
     * The stored course_modules row for one of the fixture's pages.
     *
     * @param string $key
     * @return \stdClass
     */
    private function cm(string $key): \stdClass {
        return util::cm_by_idnumber((int)$this->course->id, 'ltct:fixture-a:' . $key);
    }

    public function test_a_new_page_is_mark_as_done(): void {
        $result = $this->page('01', 1, 'manual');
        $this->assertSame('set', $result['completion']);
        $cm = $this->cm('01');
        $this->assertEquals(COMPLETION_TRACKING_MANUAL, $cm->completion);
        $this->assertEquals(0, $cm->completionview);
        $this->assertTrue(completion_rule::matches($cm, 'manual'));
        // Republishing it changes nothing.
        $this->assertSame('unchanged', $this->page('01', 1, 'manual')['completion']);
    }

    public function test_a_page_on_view_differs_and_is_left_alone_without_a_reset(): void {
        $this->page('01', 1, 'view');
        $result = $this->page('01', 1, 'manual');
        $this->assertSame('differs', $result['completion']);
        $this->assertTrue(completion_rule::matches($this->cm('01'), 'view'));
    }

    public function test_a_reset_rewrites_view_as_manual(): void {
        $this->page('01', 1, 'view');
        $result = $this->page('01', 1, 'manual', ['resetcompletion' => true]);
        $this->assertSame('reset', $result['completion']);
        $this->assertTrue(completion_rule::matches($this->cm('01'), 'manual'));
        // Once it holds the rule, a reset has nothing left to do.
        $again = $this->page('01', 1, 'manual', ['resetcompletion' => true]);
        $this->assertSame('unchanged', $again['completion']);
    }

    public function test_the_time_line_is_shown_under_the_link(): void {
        $this->page('01', 1, 'manual', ['intro' => self::TIME]);
        $cm = $this->cm('01');
        $this->assertEquals(1, $cm->showdescription);
        $cminfo = get_fast_modinfo($this->course)->get_cm((int)$cm->id);
        $this->assertStringContainsString('Estimated time:', $cminfo->get_formatted_content());
        // A page with no time line shows nothing there.
        $this->page('02', 1, 'manual');
        $this->assertEquals(0, $this->cm('02')->showdescription);
        // Taking the line away is a change, not "unchanged".
        $this->assertSame('updated', $this->page('01', 1, 'manual')['outcome']);
        $this->assertEquals(0, $this->cm('01')->showdescription);
    }

    public function test_old_lesson_sections_merge_into_one_in_order(): void {
        global $DB;
        // As a course published before issue #147 was: lesson N in section N.
        foreach (['01' => 1, '02' => 2, '03' => 3, '04' => 4] as $key => $section) {
            $this->page($key, $section, 'manual');
        }
        // A Retired section at the end, as util::ensure_retired_section() makes it.
        $retired = util::ensure_retired_section($this->course);
        // The publisher moves every page into section 1 first.
        foreach (['01', '02', '03', '04'] as $key) {
            $this->page($key, 1, 'manual');
        }

        $result = external_api::clean_returnvalue(merge_sections::execute_returns(),
            merge_sections::execute('ltct:fixture-a', 1));
        $this->assertSame(3, $result['merged']);
        $this->assertSame(0, $result['moved']);

        $modinfo = get_fast_modinfo($this->course);
        $order = [];
        foreach ($modinfo->get_section_info(1)->get_sequence_cm_infos() as $cminfo) {
            $order[] = $cminfo->idnumber;
        }
        $this->assertSame(['ltct:fixture-a:01', 'ltct:fixture-a:02', 'ltct:fixture-a:03',
            'ltct:fixture-a:04'], $order);
        // Section 0, the one section, and the Retired section, now numbered 2.
        $this->assertCount(3, $modinfo->get_section_info_all());
        $this->assertEquals(2, $DB->get_field('course_sections', 'section', ['id' => $retired->id]));

        // Nothing left to merge.
        $again = merge_sections::execute('ltct:fixture-a', 1);
        $this->assertSame(0, $again['merged']);
    }

    public function test_a_module_left_in_an_old_section_is_moved_not_deleted(): void {
        $this->page('01', 1, 'manual');
        // Something a teacher added by hand to an old lesson section.
        $label = $this->getDataGenerator()->create_module('label',
            ['course' => $this->course->id, 'section' => 3]);

        $result = merge_sections::execute('ltct:fixture-a', 1);
        $this->assertSame(1, $result['moved']);
        $this->assertSame(3, $result['merged']);
        $cminfo = get_fast_modinfo($this->course)->get_cm((int)$label->cmid);
        $this->assertEquals(1, $cminfo->sectionnum);
    }
}
