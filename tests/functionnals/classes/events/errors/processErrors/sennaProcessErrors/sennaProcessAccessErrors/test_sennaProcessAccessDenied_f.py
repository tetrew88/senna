"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.sennaProcessAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessAccessDenied
    target = SennaProcessTarget()
