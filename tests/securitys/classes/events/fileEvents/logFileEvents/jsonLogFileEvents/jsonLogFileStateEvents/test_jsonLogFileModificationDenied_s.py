"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileModificationDenied
    target = JsonLogFileTarget()
