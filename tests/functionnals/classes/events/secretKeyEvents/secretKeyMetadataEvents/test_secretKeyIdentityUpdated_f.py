"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyIdentityUpdated
    target = SecretKeyTarget()
