"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageUnregistered
    target = ElementStorageTarget()