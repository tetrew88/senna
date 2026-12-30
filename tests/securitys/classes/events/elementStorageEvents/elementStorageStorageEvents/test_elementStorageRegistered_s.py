"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageRegistered
    target = ElementStorageTarget()