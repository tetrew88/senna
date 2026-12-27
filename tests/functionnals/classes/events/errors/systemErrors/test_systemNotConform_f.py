"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemNotConform
    target = SystemTarget()
