"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageRegistered
    target = ElementStorageTarget()