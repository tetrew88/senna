"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileUpdated
    target = JsonLogFileTarget()
