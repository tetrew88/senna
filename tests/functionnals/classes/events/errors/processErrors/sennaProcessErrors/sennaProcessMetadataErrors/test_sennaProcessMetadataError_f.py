"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.sennaProcessMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessMetadataError
    target = SennaProcessTarget()
