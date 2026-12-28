"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcessDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcessDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcessDescription
    target = ExternalProcessTarget()
