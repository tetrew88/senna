"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTagsUpdated
    target = JsonLogFileTarget()
