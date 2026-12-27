"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileCreated
    target = JsonLogFileTarget()
