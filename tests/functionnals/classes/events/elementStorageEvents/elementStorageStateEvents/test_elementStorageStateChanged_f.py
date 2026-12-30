"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageStateChanged
    target = ElementStorageTarget()