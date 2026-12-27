"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_processNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessNotConform
    target = ProcessTarget()
