"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileExtraDataUpdated
    target = SecretKeyFileTarget()
