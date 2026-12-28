"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.sennaProcessMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessMetadataError
    target = SennaProcessTarget()
