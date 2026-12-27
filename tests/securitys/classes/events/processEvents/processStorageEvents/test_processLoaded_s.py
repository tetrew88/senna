"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessLoaded
    target = ProcessTarget()
