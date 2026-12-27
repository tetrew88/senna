"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerSourceNameUpdated
    target = NetworkServerTarget()
