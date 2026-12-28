"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessNotConform
    target = SennaProcessTarget()
