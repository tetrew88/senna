"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemLoaded
    target = SystemTarget()
