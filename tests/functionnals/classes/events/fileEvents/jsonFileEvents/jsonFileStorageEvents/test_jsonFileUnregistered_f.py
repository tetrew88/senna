"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileUnregistered
    target = JsonFileTarget()
