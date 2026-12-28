"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessNotConform
    target = SennaProcessTarget()
