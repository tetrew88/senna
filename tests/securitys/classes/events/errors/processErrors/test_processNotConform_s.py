"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_processNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessNotConform
    target = ProcessTarget()
