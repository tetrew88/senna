"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFilePathUpdated
    target = SecretKeyFileTarget()
