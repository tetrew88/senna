"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageDisabled
    target = ElementStorageTarget()