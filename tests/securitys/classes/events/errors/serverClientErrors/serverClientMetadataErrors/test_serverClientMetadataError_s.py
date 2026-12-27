"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.serverClientMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientMetadataError
    target = ServerClientTarget()
