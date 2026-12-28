"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaProcessDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaProcessDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaProcessDescription
    target = SennaProcessTarget()
