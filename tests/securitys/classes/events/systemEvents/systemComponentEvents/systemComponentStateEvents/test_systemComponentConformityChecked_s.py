"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentConformityChecked
    target = SystemComponentTarget()
