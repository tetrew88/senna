"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentNotConform
    target = SystemComponentTarget()
