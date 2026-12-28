"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcessDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcessDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcessDescription
    target = SennaProcessTarget()
