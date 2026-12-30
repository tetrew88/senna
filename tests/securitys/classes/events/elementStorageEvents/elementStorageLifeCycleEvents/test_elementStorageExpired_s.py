"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageExpired
    target = ElementStorageTarget()