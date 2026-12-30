"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageOperationEvents.elementStorageOpened import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageOpened_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageOpened

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageOpened
    target = ElementStorageTarget()