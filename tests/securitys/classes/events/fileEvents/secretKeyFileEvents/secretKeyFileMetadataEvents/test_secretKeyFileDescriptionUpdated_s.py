"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileDescriptionUpdated
    target = SecretKeyFileTarget()
