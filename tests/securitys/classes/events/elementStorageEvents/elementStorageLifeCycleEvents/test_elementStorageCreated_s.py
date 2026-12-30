"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageCreated
    target = ElementStorageTarget()