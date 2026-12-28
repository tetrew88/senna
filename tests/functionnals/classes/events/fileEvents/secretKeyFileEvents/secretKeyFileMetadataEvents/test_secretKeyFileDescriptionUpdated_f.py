"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileDescriptionUpdated
    target = SecretKeyFileTarget()
