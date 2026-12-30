"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageOperationEvents.elementStorageOpened import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageOpened_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageOpened

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageOpened
    target = ElementStorageTarget()