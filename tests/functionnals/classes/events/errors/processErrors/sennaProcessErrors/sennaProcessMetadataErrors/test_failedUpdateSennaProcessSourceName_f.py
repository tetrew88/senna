"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcessSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcessSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcessSourceName
    target = SennaProcessTarget()
