"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileLoaded
    target = JsonLogFileTarget()
