"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageActivated
    target = ElementStorageTarget()