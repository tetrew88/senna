"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentSaved
    target = SystemComponentTarget()
