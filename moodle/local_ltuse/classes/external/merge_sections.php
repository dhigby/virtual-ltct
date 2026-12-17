<?php
namespace local_ltuse\external;

defined('MOODLE_INTERNAL') || die();

global $CFG;
require_once($CFG->dirroot . '/course/lib.php');

use context_course;
use core_external\external_api;
use core_external\external_function_parameters;
use core_external\external_multiple_structure;
use core_external\external_single_structure;
use core_external\external_value;
use local_ltuse\util;

/**
 * Fold the sections after a course's last one into it (issue #147).
 *
 * Every module of a published course now sits in one section, section 1, with each lesson's
 * estimated time under its link. A course published before that has a section per lesson,
 * left empty once its modules move to section 1 and still named after its lessons. The
 * publisher calls this after the modules are in place and retired modules are hidden:
 * util::merge_extra_sections() moves anything still in a later section to the end of the last
 * one, keeping hidden modules hidden, then deletes the sections left empty, and puts the last
 * section in the order of `idnumbers`. Section 0, the Retired section and delegated sections
 * are left alone. Nothing is ever deleted but a section with no module in it and no summary
 * but the Estimated time line the publisher wrote there.
 *
 * Idempotent: on a course already in one section there is nothing to merge.
 */
class merge_sections extends external_api {

    public static function execute_parameters(): external_function_parameters {
        return new external_function_parameters([
            'courseidnumber' => new external_value(PARAM_RAW, 'Course idnumber'),
            'numsections' => new external_value(PARAM_INT,
                'The last section the publish uses; later ordinary sections are merged into it'),
            'idnumbers' => new external_multiple_structure(
                new external_value(PARAM_RAW, 'Course-module idnumber'),
                'The publish\'s modules in file order; the last section is put in this order',
                VALUE_DEFAULT, []),
        ]);
    }

    public static function execute(string $courseidnumber, int $numsections,
            array $idnumbers = []): array {
        $params = self::validate_parameters(self::execute_parameters(), [
            'courseidnumber' => $courseidnumber,
            'numsections' => $numsections,
            'idnumbers' => $idnumbers,
        ]);

        $course = util::course_by_idnumber($params['courseidnumber']);
        $context = context_course::instance($course->id);
        self::validate_context($context);
        require_capability('local/ltuse:publish', $context);
        require_capability('moodle/course:update', $context);
        require_capability('moodle/course:manageactivities', $context);

        $result = util::merge_extra_sections($course, $params['numsections'],
            $params['idnumbers']);
        return ['courseid' => (int)$course->id] + $result;
    }

    public static function execute_returns(): external_single_structure {
        return new external_single_structure([
            'courseid' => new external_value(PARAM_INT, 'Course id'),
            'merged' => new external_value(PARAM_INT, 'empty sections deleted'),
            'moved' => new external_value(PARAM_INT, 'modules moved into the last section first'),
            'kept' => new external_value(PARAM_INT,
                'empty sections kept because their summary is not the Estimated time line'),
            'reordered' => new external_value(PARAM_INT,
                'modules moved within the last section to put it in file order'),
        ]);
    }
}
