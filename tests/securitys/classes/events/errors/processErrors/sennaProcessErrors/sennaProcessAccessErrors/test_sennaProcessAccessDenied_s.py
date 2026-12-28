"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.sennaProcessAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessAccessDenied
    target = SennaProcessTarget()
