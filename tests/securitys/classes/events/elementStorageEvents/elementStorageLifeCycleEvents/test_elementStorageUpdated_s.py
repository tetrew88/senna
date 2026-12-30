"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageUpdated
    target = ElementStorageTarget()