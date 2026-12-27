"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileRegistered
    target = JsonLogFileTarget()
