"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileUnregistered
    target = JsonLogFileTarget()
