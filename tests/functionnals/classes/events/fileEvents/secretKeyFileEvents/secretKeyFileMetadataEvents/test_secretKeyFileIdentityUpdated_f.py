"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileIdentityUpdated
    target = SecretKeyFileTarget()
