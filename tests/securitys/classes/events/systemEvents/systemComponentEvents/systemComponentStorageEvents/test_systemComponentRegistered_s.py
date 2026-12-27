"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentRegistered
    target = SystemComponentTarget()
