"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileCreated
    target = LogFileTarget()
