"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessSerializationErrors.externalProcessSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessSerializationError
    target = ExternalProcessTarget()
