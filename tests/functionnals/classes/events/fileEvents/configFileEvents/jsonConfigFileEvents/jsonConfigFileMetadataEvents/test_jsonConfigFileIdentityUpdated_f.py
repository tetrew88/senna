"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileIdentityUpdated
    target = JsonConfigFileTarget()
