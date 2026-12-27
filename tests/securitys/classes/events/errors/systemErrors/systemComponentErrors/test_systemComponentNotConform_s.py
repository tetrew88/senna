"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentNotConform
    target = SystemComponentTarget()
