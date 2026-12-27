"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileUpdated
    target = LogFileTarget()
