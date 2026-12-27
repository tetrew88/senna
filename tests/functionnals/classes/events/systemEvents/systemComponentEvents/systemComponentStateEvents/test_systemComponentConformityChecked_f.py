"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentConformityChecked
    target = SystemComponentTarget()
