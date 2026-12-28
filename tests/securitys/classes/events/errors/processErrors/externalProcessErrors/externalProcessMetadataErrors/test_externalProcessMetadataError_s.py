"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.externalProcessMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessMetadataError
    target = ExternalProcessTarget()
