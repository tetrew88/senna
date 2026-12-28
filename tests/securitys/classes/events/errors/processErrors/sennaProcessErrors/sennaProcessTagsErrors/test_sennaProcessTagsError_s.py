"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.sennaProcessTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTagsError
    target = SennaProcessTarget()
