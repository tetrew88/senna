"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentUnregistered
    target = SystemComponentTarget()
