"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.externalProcessMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessMetadataError
    target = ExternalProcessTarget()
