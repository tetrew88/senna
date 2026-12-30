"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStoragePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStoragePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStoragePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStoragePriorityChanged
    target = ElementStorageTarget()