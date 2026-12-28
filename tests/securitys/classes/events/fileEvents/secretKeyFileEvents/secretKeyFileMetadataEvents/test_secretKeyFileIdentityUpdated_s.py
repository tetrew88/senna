"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileIdentityUpdated
    target = SecretKeyFileTarget()
