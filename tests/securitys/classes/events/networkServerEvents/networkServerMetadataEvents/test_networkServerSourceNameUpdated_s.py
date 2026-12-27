"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerSourceNameUpdated
    target = NetworkServerTarget()
