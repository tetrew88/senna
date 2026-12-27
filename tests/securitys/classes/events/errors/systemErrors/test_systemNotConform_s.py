"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemNotConform
    target = SystemTarget()
