"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcessSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcessSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcessSourceName
    target = ExternalProcessTarget()
