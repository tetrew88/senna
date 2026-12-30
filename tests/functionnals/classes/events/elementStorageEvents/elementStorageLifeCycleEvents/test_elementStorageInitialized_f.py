"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageInitialized
    target = ElementStorageTarget()