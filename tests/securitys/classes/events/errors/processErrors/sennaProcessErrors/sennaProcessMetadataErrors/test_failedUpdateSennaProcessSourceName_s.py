"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaProcessSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaProcessSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaProcessSourceName
    target = SennaProcessTarget()
