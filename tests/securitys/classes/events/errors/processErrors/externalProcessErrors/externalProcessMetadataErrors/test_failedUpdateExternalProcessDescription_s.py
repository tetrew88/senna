"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalProcessDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalProcessDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalProcessDescription
    target = ExternalProcessTarget()
