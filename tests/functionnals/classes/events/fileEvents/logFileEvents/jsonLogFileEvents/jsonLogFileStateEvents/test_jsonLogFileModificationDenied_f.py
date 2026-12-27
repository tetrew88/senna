"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileModificationDenied
    target = JsonLogFileTarget()
