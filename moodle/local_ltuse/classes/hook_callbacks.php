<?php
namespace local_ltuse;

defined('MOODLE_INTERNAL') || die();

use moodle_url;
use navigation_node;

/**
 * Callbacks registered in db/hooks.php.
 */
class hook_callbacks {

    /**
     * Add "Mentoring" to the primary navigation for anyone with a mentor or a learner (spec
     * 003, research R3). Nobody else sees it, so the site gains no item for most users.
     *
     * Add "Pathways" for every signed-in user (spec 006, R10; FR-009): the dashboard is the
     * landing page and carries the primary navigation. Add "Assign pathways" only for someone
     * who may assign a pathway to some cohort (contracts/pages.md "Navigation").
     *
     * @param \core\hook\navigation\primary_extend $hook
     */
    public static function primary_extend(\core\hook\navigation\primary_extend $hook): void {
        global $USER;
        if (!isloggedin() || isguestuser() || during_initial_install()) {
            return;
        }
        $primary = $hook->get_primaryview();
        if (mentoring::has_relationship((int)$USER->id)) {
            $primary->add(get_string('mentoring', 'local_ltuse'),
                new moodle_url('/local/ltuse/mentoring.php'), navigation_node::TYPE_CUSTOM, null,
                'local_ltuse_mentoring');
        }
        $primary->add(get_string('pathways', 'local_ltuse'),
            new moodle_url('/local/ltuse/pathways.php'), navigation_node::TYPE_CUSTOM, null,
            'local_ltuse_pathways');
        if (self::may_assign_pathways((int)$USER->id)) {
            $primary->add(get_string('pathway:manage', 'local_ltuse'),
                new moodle_url('/local/ltuse/pathways_manage.php'), navigation_node::TYPE_CUSTOM, null,
                'local_ltuse_pathways_manage');
        }
    }

    /**
     * Whether the user may assign a pathway to at least one cohort: the cheap form of
     * pathway\assignments::may_assign() over every cohort, read on every page. The site team
     * holds moodle/cohort:assign at system context; an organisation manager manages at least
     * one organisation (spec 002), whose member cohort they may assign to. The Assign page
     * itself still checks may_assign() for each cohort.
     *
     * @param int $userid
     * @return bool
     */
    private static function may_assign_pathways(int $userid): bool {
        global $CFG;
        if (has_capability('moodle/cohort:assign', \context_system::instance(), $userid)) {
            return true;
        }
        require_once($CFG->dirroot . '/local/ltuse/lib.php');
        return (bool)\local_ltuse_managed_organisation_keys($userid);
    }

    /**
     * Add "My organisation" to the user menu for a member of any ltct:org:<key>:managers
     * cohort (spec 002 amendment 2026-10-02, research R10). Nobody else sees it. The hook is
     * dispatched from user_get_user_navigation_info() (user/lib.php:970 on MOODLE_502_STABLE);
     * an item is a stdClass with itemtype 'link', url, title and titleidentifier, as core's own
     * menu items are, or add_navitem() drops it (user/classes/hook/extend_user_menu.php).
     *
     * @param \core_user\hook\extend_user_menu $hook
     */
    public static function user_menu(\core_user\hook\extend_user_menu $hook): void {
        global $CFG, $USER;
        if (!isloggedin() || isguestuser() || during_initial_install()) {
            return;
        }
        require_once($CFG->dirroot . '/local/ltuse/lib.php');
        if (!local_ltuse_managed_organisation_keys((int)$USER->id)) {
            return;
        }
        $hook->add_navitem((object)[
            'itemtype' => 'link',
            'url' => new moodle_url('/local/ltuse/organisation.php'),
            'title' => get_string('organisation', 'local_ltuse'),
            'titleidentifier' => 'organisation,local_ltuse',
        ]);
    }

    /**
     * Say which time zone the office-hours booking page's times are in, with a link to change
     * it (spec 011, research R14; plan decision 2). Only on that scheduler's own pages; never a
     * redirect. The hook is dispatched from core_renderer::standard_top_of_body_html()
     * (lib/classes/output/core_renderer.php:308 on MOODLE_502_STABLE).
     *
     * @param \core\hook\output\before_standard_top_of_body_html_generation $hook
     */
    public static function top_of_body(\core\hook\output\before_standard_top_of_body_html_generation $hook): void {
        global $PAGE, $USER;
        if (!isloggedin() || isguestuser() || during_initial_install()) {
            return;
        }
        // A plain read: moodle_page has __get but no __isset (lib/pagelib.php), so `??` would
        // always give null. magic_get_cm() returns null on a page with no module.
        $cm = $PAGE->cm;
        if (!timezone_notice::applies((string)$PAGE->pagetype, $cm ? (string)$cm->idnumber : null)) {
            return;
        }
        $notice = timezone_notice::describe((string)($USER->timezone ?? ''), \core_date::get_user_timezone($USER));
        $link = \html_writer::link(new moodle_url('/user/edit.php', ['returnto' => 'profile']),
            get_string('tznotice:change', 'local_ltuse'));
        $hook->add_html($hook->renderer->notification(
            get_string($notice['string'], 'local_ltuse', s($notice['zone'])) . ' ' . $link,
            \core\output\notification::NOTIFY_INFO, false));
    }

    /**
     * End a lesson page with one button: "Next: <name>" for the next lesson, or "Back to the
     * course" on the last one (spec 007, research R6; contracts/learner-ui.md). Boost's course
     * index hides core's own previous/next links (core_renderer::activity_navigation(),
     * lib/classes/output/core_renderer.php:488-493 on MOODLE_502_STABLE), so without this a
     * lesson page has no way on but a menu. Only on a module's view page in a published course
     * (learner_home_rules::applies_next()), and the next cm follows activity_navigation()'s own
     * rule (:497-505). The hook is built and dispatched in core_renderer::footer() (:965-967),
     * before container_end_all(), so the button lands inside div[role=main] under the lesson,
     * in the content column. (after_standard_main_region_html_generation would not: Boost
     * prints it after the page footer, outside #page; theme/boost/templates/drawers.mustache:181.)
     * Web only: the app has its own module navigation.
     *
     * MARK AS DONE (issue #147). A lesson page is completed by the learner, not by opening it.
     * Core puts its "Mark as done" button in the activity header, at the top; a learner who
     * has just finished reading is at the bottom. So the same button goes beside Next here:
     * core's own template, core_course/completion_manual, filled by core's own renderable,
     * core_course\output\activity_completion, so it looks, reads and behaves like core's and
     * calls core's web service (core_course/manual_completion_toggle). Only where core would
     * show it on this page: a module with manual completion
     * (cm_completion_details::show_manual_completion()). Core's toggle re-renders only the
     * button clicked, so a short listener re-renders the page's other button for the same
     * module, and the top and bottom never disagree. The app shows core's own toggle.
     *
     * @param \core\hook\output\before_footer_html_generation $hook
     */
    public static function before_footer(\core\hook\output\before_footer_html_generation $hook): void {
        global $PAGE, $USER;
        if (!isloggedin() || isguestuser() || during_initial_install()) {
            return;
        }
        // A plain read: moodle_page has __get but no __isset (lib/pagelib.php), so `??` would
        // always give null. magic_get_cm() returns null on a page with no module.
        $cm = $PAGE->cm;
        if (!$cm || !learner_home_rules::applies_next((string)$PAGE->pagelayout, (string)$PAGE->pagetype,
                $PAGE->context->contextlevel == CONTEXT_MODULE, (string)$PAGE->course->idnumber)) {
            return;
        }
        $cms = [];
        foreach (get_fast_modinfo($PAGE->course)->get_cms() as $other) {
            $cms[] = [
                'id' => (int)$other->id,
                'name' => $other->name,
                'url' => $other->url,
                'uservisible' => (bool)$other->uservisible,
                'stealth' => (bool)$other->is_stealth(),
                // activity_navigation() also passes over a module type that never shows on the
                // course page (mod_qbank), so this does too.
                'hasurl' => $other->url !== null && $other->is_of_type_that_can_display(),
            ];
        }
        $next = learner_home_rules::next_cm($cms, (int)$cm->id);
        if (!empty($next['absent'])) {
            return;
        }
        if ($next !== null) {
            $link = \html_writer::link($next['url'],
                get_string('nextlesson', 'local_ltuse', format_string($next['name'])),
                ['class' => 'btn btn-primary']);
        } else {
            $link = \html_writer::link(course_get_url($PAGE->course), get_string('backtocourse', 'local_ltuse'),
                ['class' => 'btn btn-secondary']);
        }
        $hook->add_html(\html_writer::div(self::mark_done_button($hook->renderer, (int)$cm->id,
            (int)$USER->id) . $link, 'ltuse-next'));
    }

    /**
     * Core's manual completion button for this module, or '' where core would not show one.
     *
     * @param \renderer_base $output
     * @param int $cmid
     * @param int $userid
     * @return string HTML
     */
    private static function mark_done_button(\renderer_base $output, int $cmid, int $userid): string {
        global $CFG, $PAGE;
        require_once($CFG->libdir . '/completionlib.php');
        $cminfo = get_fast_modinfo($PAGE->course)->get_cm($cmid);
        if ((int)$cminfo->completion !== COMPLETION_TRACKING_MANUAL) {
            return '';
        }
        $details = \core_completion\cm_completion_details::get_instance($cminfo, $userid);
        if (!$details->has_completion() || !$details->show_manual_completion()) {
            return '';
        }
        $button = new \core_course\output\activity_completion($cminfo, $details, false);
        $html = $output->render_from_template('core_course/completion_manual',
            $button->export_for_template($output));
        // Keep the header's button and this one in step: core's toggle re-renders only the
        // button that was clicked. The event and the template are core's
        // (core_course/events manualCompletionToggled, MOODLE_502_STABLE).
        $PAGE->requires->js_amd_inline("
            require(['core/templates'], function(Templates) {
                document.addEventListener('core_course:manualcompletiontoggled', function(e) {
                    var d = e.detail || {};
                    if (String(d.cmid) !== '{$cmid}') {
                        return;
                    }
                    document.querySelectorAll(
                        'button[data-action=\"toggle-manual-completion\"][data-cmid=\"{$cmid}\"]'
                    ).forEach(function(other) {
                        if (other === e.target) {
                            return;
                        }
                        Templates.renderForPromise('core_course/completion_manual', {
                            cmid: d.cmid, activityname: d.activityname, istrackeduser: true,
                            overallcomplete: d.completed, overallincomplete: !d.completed,
                            normalbutton: !other.classList.contains('btn-sm')
                        }).then(function(r) {
                            var id = other.getAttribute('aria-describedby');
                            var desc = id ? document.getElementById(id) : null;
                            Templates.replaceNode(other, r.html, r.js);
                            if (desc) {
                                desc.remove();
                            }
                            return null;
                        }).catch(function() {
                            return null;
                        });
                    });
                });
            });
        ");
        return \html_writer::span($html, 'ltuse-markdone');
    }
}
