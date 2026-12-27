"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileCreated
    target = JsonLogFileTarget()
