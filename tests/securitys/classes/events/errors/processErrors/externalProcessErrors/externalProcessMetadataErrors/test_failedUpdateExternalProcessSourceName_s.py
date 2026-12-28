"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalProcessSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalProcessSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalProcessSourceName
    target = ExternalProcessTarget()
