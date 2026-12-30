"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageModificationDenied
    target = ElementStorageTarget()