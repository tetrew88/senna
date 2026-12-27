"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileUpdated
    target = LogFileTarget()
